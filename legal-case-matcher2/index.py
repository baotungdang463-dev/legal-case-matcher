from app import app

def handler(environ, start_response):
    """
    阿里云函数计算入口函数
    environ：包含请求信息的环境变量
    start_response：用于开始响应的函数
    """
    # 调用Flask应用处理请求
    return app(environ, start_response)