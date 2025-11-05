import speech_recognition as sr

def recognize_speech():
    """语音识别主函数"""
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("请说话...")
        audio = recognizer.listen(source)
        
    try:
        text = recognizer.recognize_google(audio, language='zh-CN')
        print(f"识别结果: {text}")
        return text
    except sr.UnknownValueError:
        print("无法识别语音")
    except sr.RequestError as e:
        print(f"请求错误: {e}")

if __name__ == "__main__":
    recognize_speech()