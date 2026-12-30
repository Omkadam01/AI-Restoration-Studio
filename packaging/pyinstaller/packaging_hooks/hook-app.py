"""Custom PyInstaller hook for AI Restoration Studio v2.0."""

from PyInstaller.utils.hooks import collect_data_files

datas = collect_data_files("transformers", include_py_files=False)
