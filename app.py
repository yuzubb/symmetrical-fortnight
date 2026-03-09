from flask import Flask, jsonify
import subprocess

app = Flask(__name__)

@app.route('/stream/<path:video_url>')
def get_stream(video_url):
    try:
        # pkgで入れたyt-dlpコマンドを直接呼び出し
        # itag 18を指定。存在しない場合は360p以下で一番良いものを探す
        cmd = ["yt-dlp", "-f", "18/best[height<=360]", "-g", video_url]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        stream_url = result.stdout.strip()
        
        return jsonify({
            "status": "success",
            "url": stream_url
        })
    except subprocess.CalledProcessError as e:
        return jsonify({"status": "error", "message": "yt-dlp failed", "details": e.stderr}), 500
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == '__main__':
    # 外部(同一Wi-Fi内の他デバイス)からも見たい場合は 0.0.0.0
    app.run(host='0.0.0.0', port=5000)
