# FIRE AI Service

## 開發環境

`python -m uvicorn app.main:app --reload` 是啟動 FastAPI 開發伺服器的指令。

### 第一次設定

建立虛擬環境並安裝套件：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

啟動 API server：

```powershell
python -m uvicorn app.main:app --reload
```

### 後續啟動

如果 `.venv` 已經存在，而且套件已經安裝過，只需要啟用虛擬環境並啟動 API server：

```powershell
.\.venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload
```

只有在 `requirements.txt` 有變更時，才需要重新安裝套件：

```powershell
pip install -r requirements.txt
```

## API 測試

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/health
- http://127.0.0.1:8000/api/monthly-reports/health
