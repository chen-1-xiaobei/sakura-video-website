# test_api.ps1 - API测试脚本

$baseUrl = "http://localhost:5000"

Write-Host "=== 测试视频网站API ===" -ForegroundColor Green

# 1. 测试视频列表
Write-Host "`n1. 测试视频列表API..." -ForegroundColor Yellow
try {
    $vodList = Invoke-RestMethod -Uri "$baseUrl/vod_list?page=1" -Method GET
    Write-Host "视频列表API测试成功" -ForegroundColor Green
    Write-Host "返回数据: $($vodList | ConvertTo-Json -Depth 3)" -ForegroundColor White
} catch {
    Write-Host "视频列表API测试失败: $($_.Exception.Message)" -ForegroundColor Red
}

# 2. 用户注册
Write-Host "`n2. 测试用户注册..." -ForegroundColor Yellow
try {
    $register = Invoke-RestMethod -Uri "$baseUrl/auth/register" -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"name":"testuser","password":"testpass"}'
    Write-Host "用户注册成功" -ForegroundColor Green
    Write-Host "返回数据: $($register | ConvertTo-Json -Depth 3)" -ForegroundColor White
} catch {
    Write-Host "用户注册失败: $($_.Exception.Message)" -ForegroundColor Red
}

# 3. 用户登录
Write-Host "`n3. 测试用户登录..." -ForegroundColor Yellow
try {
    $login = Invoke-RestMethod -Uri "$baseUrl/auth/login" -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"name":"testuser","password":"testpass"}'
    Write-Host "用户登录成功" -ForegroundColor Green
    $token = $login.data.token
    Write-Host "Token: $token" -ForegroundColor Cyan
} catch {
    Write-Host "用户登录失败: $($_.Exception.Message)" -ForegroundColor Red
    $token = $null
}

# 4. 获取用户信息（需要token）
if ($token) {
    Write-Host "`n4. 测试获取用户信息..." -ForegroundColor Yellow
    try {
        $userInfo = Invoke-RestMethod -Uri "$baseUrl/auth/user" -Method GET -Headers @{"Authorization"=$token; "Content-Type"="application/json"}
        Write-Host "获取用户信息成功" -ForegroundColor Green
        Write-Host "用户数据: $($userInfo | ConvertTo-Json -Depth 3)" -ForegroundColor White
    } catch {
        Write-Host "获取用户信息失败: $($_.Exception.Message)" -ForegroundColor Red
    }
}

Write-Host "`n=== API测试完成 ===" -ForegroundColor Green