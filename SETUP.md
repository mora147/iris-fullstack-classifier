# Run the Iris full-stack assignment

These files extend the original repository; merge them into its root, keeping the existing API and model files.

1. Start Docker Desktop.
2. If `api/.env` is missing (for example, after cloning from GitHub), copy `api/.env.example` to `api/.env`. In PowerShell: `Copy-Item api/.env.example api/.env`.
3. Run `docker compose up --build` from the root.
4. Open http://localhost:8501 and submit the default measurements (expected Setosa).
5. Open http://localhost:8000/docs to test the API.
6. In a second terminal run `docker compose exec db psql -U postgres -d iris -c "SELECT * FROM inferences ORDER BY id DESC;"` to inspect saved records.
7. Stop with `docker compose down` (the data volume persists).

The database credentials are local demonstration defaults only. Keep `.env` ignored by Git; commit `.env.example` so reviewers can recreate it. If port 5432 is in use, change the host port in compose.yaml to 5433; keep the internal DATABASE_URL unchanged.
