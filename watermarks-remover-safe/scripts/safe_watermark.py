#!/usr/bin/env python3
"""Local-only, narrowly scoped, authorized file hygiene. No network."""
import argparse, hashlib, io, json, os, re, sys
from pathlib import Path

LIMIT = 64 * 1024 * 1024

def digest(data):
    return hashlib.sha256(data).hexdigest()

def load(path):
    if not path.is_file() or path.is_symlink():
        raise ValueError("需指定一般檔案，拒絕符號連結")
    with path.open("rb") as f:
        data = f.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("檔案超過 64 MiB 安全上限")
    return data

def new_file(path, data):
    # Exclusive create prevents any existing file or symlink overwrite.
    with path.open("xb") as f:
        try:
            f.write(data)
        except BaseException:
            f.close()
            path.unlink(missing_ok=True)
            raise

def pdf_info(data):
    from pypdf import PdfReader
    r = PdfReader(io.BytesIO(data), strict=True)
    if r.is_encrypted:
        raise ValueError("加密 PDF：不處理")
    root = r.trailer["/Root"]
    names = root.get("/Names")
    names = names.get_object() if names else {}
    protected = bool(
        any(k in root for k in ("/AcroForm", "/Perms", "/DSS", "/AF"))
        or "/EmbeddedFiles" in names
        or re.search(rb"/(?:ByteRange|DocMDP|Sig|EmbeddedFile)\b", data)
        or b"c2pa" in data.lower()
    )
    marks = []
    for i,p in enumerate(r.pages, 1):
        for ref in p.get("/Annots", []):
            annot = ref.get_object()
            if annot.get("/Subtype") == "/Watermark":
                marks.append(i)
            if annot.get("/Subtype") in ("/FileAttachment", "/Widget") or "/AF" in annot:
                protected = True
        if "/AF" in p:
            protected = True
    return r, protected, marks

def pdf_fingerprint(reader):
    return [(tuple(float(v) for v in p.mediabox),
             tuple(float(v) for v in p.cropbox), p.rotation, p.extract_text())
            for p in reader.pages]

def inspect(path, data):
    ext = path.suffix.lower()
    result={"sha256": digest(data), "bytes":len(data), "type":ext}
    if ext in (".txt",".md"):
        s=data.decode("utf-8")
        result.update(initial_bom=int(s.startswith("\ufeff")), zero_width_spaces=s.count("\u200b"))
    elif ext==".pdf":
        r, protected, marks=pdf_info(data)
        result.update(pages=len(r.pages), protected_or_complex=protected, watermark_annotation_count=len(marks), watermark_pages=marks)
    elif ext in (".png",".jpg",".jpeg",".webp",".tif",".tiff"):
        from PIL import Image
        with Image.open(io.BytesIO(data)) as im:
            info=im.info
            result.update(dimensions=list(im.size),format=im.format,has_exif=bool(info.get("exif")),has_xmp=any("xmp" in k.lower() for k in info), has_icc=bool(info.get("icc_profile")), note="僅檢查部分中繼資料存在性；不判定可見或隱藏浮水印")
    else:
        raise ValueError("格式不支援")
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("action",choices=["inspect","clean-text","clean-pdf"])
    p.add_argument("input",type=Path)
    p.add_argument("output",type=Path,nargs="?")
    p.add_argument("--authorized",action="store_true")
    p.add_argument("--remove-bom",action="store_true")
    p.add_argument("--remove-zero-width-space",action="store_true")
    a=p.parse_args()
    data=load(a.input)
    result=inspect(a.input,data)
    if a.action=="inspect":
        print(json.dumps(result,ensure_ascii=False)); return
    if not a.authorized or not a.output or a.input.suffix.lower()!=a.output.suffix.lower():
        raise ValueError("須明確授權並指定新的相同格式輸出檔")
    if a.output.exists() or a.output.is_symlink():
        raise ValueError("輸出檔已存在；拒絕覆寫")
    if a.action=="clean-text":
        if a.input.suffix.lower() not in (".txt",".md") or not (a.remove_bom or a.remove_zero_width_space):
            raise ValueError("只支援 UTF-8 TXT/MD，且須指定確切清理項目")
        s=data.decode("utf-8")
        bom=int(a.remove_bom and s.startswith("\ufeff"))
        if bom: s=s[1:]
        zw=s.count("\u200b") if a.remove_zero_width_space else 0
        if zw: s=s.replace("\u200b","")
        out=s.encode("utf-8")
        result.update(removed_bom=bom,removed_zero_width_space=zw)
    else:
        if a.input.suffix.lower()!=".pdf":
            raise ValueError("只支援 PDF")
        from pypdf import PdfWriter
        from pypdf.generic import NameObject, ArrayObject
        r,protected,marks=pdf_info(data)
        if protected: raise ValueError("PDF 具簽章、表單、附件或其他保護跡象；拒絕修改")
        if not marks: raise ValueError("未發現明確 /Watermark 註解，不能自動清理")
        fingerprint=pdf_fingerprint(r)
        w=PdfWriter(clone_from=r)
        for page in w.pages:
            if "/Annots" in page:
                page[NameObject("/Annots")]=ArrayObject([ref for ref in page["/Annots"] if ref.get_object().get("/Subtype")!="/Watermark"])
        buf=io.BytesIO(); w.write(buf); out=buf.getvalue()
        rr,_,remaining=pdf_info(out)
        if remaining or pdf_fingerprint(rr)!=fingerprint:
            raise ValueError("PDF 驗證不符，未輸出")
        result.update(removed_watermark_annotations=len(marks),verified_page_geometry_and_extracted_text=True,visual_review_required=True)
    if load(a.input)!=data:
        raise ValueError("原檔在處理期間發生異動")
    new_file(a.output,out)
    result.update(output_sha256=digest(out),original_unchanged=True)
    print(json.dumps(result,ensure_ascii=False))

if __name__=="__main__":
    try: main()
    except Exception as exc:
        print(f"未完成：{type(exc).__name__}: {exc}",file=sys.stderr)
        sys.exit(1)
