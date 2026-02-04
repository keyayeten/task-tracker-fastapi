$BASE_URL = "http://localhost:8000/api/v1"

Write-Host "=== CREATE USERS ==="

$user1 = Invoke-RestMethod -Method POST "$BASE_URL/users" `
  -ContentType "application/json" `
  -Body '{"email": "author@test.com"}'

$user2 = Invoke-RestMethod -Method POST "$BASE_URL/users" `
  -ContentType "application/json" `
  -Body '{"email": "assignee@test.com"}'

$AUTHOR_ID = $user1.id
$ASSIGNEE_ID = $user2.id

$user1
$user2

Write-Host "`n=== CREATE TASK ==="

$task = Invoke-RestMethod -Method POST "$BASE_URL/tasks" `
  -ContentType "application/json" `
  -Body (@{
    title = "Test task"
    description = "Test description"
    author_id = $AUTHOR_ID
    assignee_id = $ASSIGNEE_ID
  } | ConvertTo-Json)

$TASK_ID = $task.id
$task

Write-Host "`n=== GET TASK ==="
Invoke-RestMethod "$BASE_URL/tasks/$TASK_ID"

Write-Host "`n=== UPDATE TASK ==="
Invoke-RestMethod -Method PATCH "$BASE_URL/tasks/$TASK_ID" `
  -ContentType "application/json" `
  -Body '{"status": "in_progress"}'

Write-Host "`n=== LIST TASKS ==="
Invoke-RestMethod "$BASE_URL/tasks?status=in_progress"

Write-Host "`n=== ADD COMMENT ==="
$comment = Invoke-RestMethod -Method POST "$BASE_URL/tasks/$TASK_ID/comments" `
  -ContentType "application/json" `
  -Body (@{
    author_id = $AUTHOR_ID
    text = "First comment"
  } | ConvertTo-Json)

$COMMENT_ID = $comment.id
$comment

Write-Host "`n=== LIST COMMENTS ==="
Invoke-RestMethod "$BASE_URL/tasks/$TASK_ID/comments"

Write-Host "`n=== UPDATE COMMENT ==="
Invoke-RestMethod -Method PATCH "$BASE_URL/tasks/$TASK_ID/comments/$COMMENT_ID" `
  -ContentType "application/json" `
  -Body '{"text": "Updated comment"}'

Write-Host "`n=== DELETE TASK ==="
Invoke-WebRequest -Method DELETE "$BASE_URL/tasks/$TASK_ID"

Write-Host "`n=== GET TASK AFTER DELETE (expect 404) ==="
Invoke-WebRequest "$BASE_URL/tasks/$TASK_ID"
