from pathlib import Path
from tempfile import TemporaryDirectory
import zipfile

from fastapi import FastAPI, File, HTTPException, UploadFile

from audit_pipeline import run_audit

app = FastAPI(title="Unity Accessibility Audit API")


@app.post("/audit")
async def audit_unity_build(file: UploadFile = File(...)) -> dict:
    """
    Accept a Unity build zip file, extract it, run the audit pipeline,
    and return structured JSON results.
    """
    if not file.filename or not file.filename.lower().endswith(".zip"):
        raise HTTPException(status_code=400, detail="Expected a .zip upload.")

    with TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        zip_path = temp_path / "upload.zip"
        extract_dir = temp_path / "extracted"
        extract_dir.mkdir(parents=True, exist_ok=True)

        uploaded_bytes = await file.read()
        zip_path.write_bytes(uploaded_bytes)

        try:
            with zipfile.ZipFile(zip_path, "r") as archive:
                archive.extractall(extract_dir)
        except zipfile.BadZipFile as exc:
            raise HTTPException(status_code=400, detail="Invalid zip file.") from exc

        results = run_audit(str(extract_dir))
        return results
