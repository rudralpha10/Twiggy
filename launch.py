import getpass,os,threading,webbrowser
import uvicorn
if __name__=='__main__':
    key=getpass.getpass("Gemini API key (hidden, Enter skips Gemini): ").strip()
    if key:
        os.environ['GEMINI_API_KEY']=key
    else:
        os.environ.pop('GEMINI_API_KEY',None)
    threading.Timer(3,lambda:webbrowser.open('http://127.0.0.1:8000')).start()
    uvicorn.run('app:app',host='127.0.0.1',port=8000)
