---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.VideoCapture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.VideoCapture.html"
source_sha256: e82e91650ecf42496e6a922900e389be380f78483ef8550b684e04f85c41488b
---

# VideoCapture

class in
UnityEngine.Windows.WebCam

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Records a video from the web camera directly to disk.

This API is supported in the Windows Players (Standalone and Universal Windows Platform) and in the Windows Editor. The final video recording will be stored on the local file system in the MP4 format. VideoCapture is implemented using the WinRT interface: Windows.Media.Capture.IMediaCapture.
  
For more information, see Microsoft documentation on [Windows MediaCapture](https://docs.microsoft.com/en-us/uwp/api/Windows.Media.Capture.MediaCapture).  
  
**Note:** Universal Windows Platform requires both webcam and microphone capabilities.

```csharp
using UnityEngine;
using System.Collections;
using System.Linq;
using UnityEngine.Windows.WebCam;

public class VideoCaptureExample : MonoBehaviour
{
    static readonly float MaxRecordingTime = 5.0f;

    VideoCapture m_VideoCapture = null;
    float m_stopRecordingTimer = float.MaxValue;
    bool m_isStoppingRecording = false;

    void Start()
    {
        StartVideoCaptureTest();
    }

    void Update()
    {
        if (m_VideoCapture == null || !m_VideoCapture.IsRecording)
        {
            return;
        }

        if (!m_isStoppingRecording && Time.time > m_stopRecordingTimer)
        {
            m_isStoppingRecording = true;
            m_VideoCapture.StopRecordingAsync(OnStoppedRecordingVideo);
        }
    }

    void StartVideoCaptureTest()
    {
        Resolution cameraResolution = VideoCapture.SupportedResolutions.OrderByDescending((res) => res.width * res.height).First();
        Debug.Log(cameraResolution);

        float cameraFramerate = VideoCapture.GetSupportedFrameRatesForResolution(cameraResolution).OrderByDescending((fps) => fps).First();
        Debug.Log(cameraFramerate);

        VideoCapture.CreateAsync(false, delegate(VideoCapture videoCapture)
        {
            if (videoCapture != null)
            {
                m_VideoCapture = videoCapture;
                Debug.Log("Created VideoCapture Instance!");

                CameraParameters cameraParameters = new CameraParameters();
                cameraParameters.hologramOpacity = 0.0f;
                cameraParameters.frameRate = cameraFramerate;
                cameraParameters.cameraResolutionWidth = cameraResolution.width;
                cameraParameters.cameraResolutionHeight = cameraResolution.height;
                cameraParameters.pixelFormat = CapturePixelFormat.BGRA32;

                m_VideoCapture.StartVideoModeAsync(cameraParameters,
                    VideoCapture.AudioState.ApplicationAndMicAudio,
                    OnStartedVideoCaptureMode);
            }
            else
            {
                Debug.LogError("Failed to create VideoCapture Instance!");
            }
        });
    }

    void OnStartedVideoCaptureMode(VideoCapture.VideoCaptureResult result)
    {
        if (!result.success)
        {
            Debug.LogError(string.Format("Failed to start video capture mode. HRESULT: 0x{0:X8}", (uint)result.hResult));
            m_VideoCapture.Dispose();
            m_VideoCapture = null;
            return;
        }

        Debug.Log("Started Video Capture Mode!");
        string timeStamp = Time.time.ToString().Replace(".", "").Replace(":", "");
        string filename = string.Format("TestVideo_{0}.mp4", timeStamp);
        string filepath = System.IO.Path.Combine(Application.persistentDataPath, filename);
        filepath = filepath.Replace("/", @"\");
        m_VideoCapture.StartRecordingAsync(filepath, OnStartedRecordingVideo);
    }

    void OnStoppedVideoCaptureMode(VideoCapture.VideoCaptureResult result)
    {
        if (result.success)
            Debug.Log("Stopped Video Capture Mode!");
        else
            Debug.LogError(string.Format("Failed to stop video capture mode. HRESULT: 0x{0:X8}", (uint)result.hResult));

        m_VideoCapture.Dispose();
        m_VideoCapture = null;
    }

    void OnStartedRecordingVideo(VideoCapture.VideoCaptureResult result)
    {
        if (!result.success)
        {
            Debug.LogError(string.Format("Failed to start recording video. HRESULT: 0x{0:X8}", (uint)result.hResult));
            m_VideoCapture.StopVideoModeAsync(OnStoppedVideoCaptureMode);
            return;
        }

        Debug.Log("Started Recording Video!");
        m_stopRecordingTimer = Time.time + MaxRecordingTime;
    }

    void OnStoppedRecordingVideo(VideoCapture.VideoCaptureResult result)
    {
        if (result.success)
            Debug.Log("Stopped Recording Video!");
        else
            Debug.LogError(string.Format("Failed to stop recording video. HRESULT: 0x{0:X8}", (uint)result.hResult));

        m_VideoCapture.StopVideoModeAsync(OnStoppedVideoCaptureMode);
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [SupportedResolutions](Windows.WebCam.VideoCapture.SupportedResolutions.md) | A list of all the supported device resolutions for recording videos. |

### Properties

| Property | Description |
| --- | --- |
| [IsRecording](Windows.WebCam.VideoCapture.IsRecording.md) | Indicates whether or not the VideoCapture instance is currently recording video. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Windows.WebCam.VideoCapture.Dispose.md) | You must call Dispose to shutdown the VideoCapture instance and release the underlying WinRT objects. |
| [GetUnsafePointerToVideoDeviceController](Windows.WebCam.VideoCapture.GetUnsafePointerToVideoDeviceController.md) | Provides a COM pointer to the native IVideoDeviceController. |
| [StartRecordingAsync](Windows.WebCam.VideoCapture.StartRecordingAsync.md) | Asynchronously records a video from the web camera to the file system. |
| [StartVideoModeAsync](Windows.WebCam.VideoCapture.StartVideoModeAsync.md) | Asynchronously starts video mode. |
| [StopRecordingAsync](Windows.WebCam.VideoCapture.StopRecordingAsync.md) | Asynchronously stops recording a video from the web camera to the file system. |
| [StopVideoModeAsync](Windows.WebCam.VideoCapture.StopVideoModeAsync.md) | Asynchronously stops video mode. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateAsync](Windows.WebCam.VideoCapture.CreateAsync.md) | Asynchronously creates an instance of a VideoCapture object that can be used to record videos from the web camera to disk. |
| [GetSupportedFrameRatesForResolution](Windows.WebCam.VideoCapture.GetSupportedFrameRatesForResolution.md) | Returns the supported frame rates at which a video can be recorded given a resolution. |

### Delegates

| Delegate | Description |
| --- | --- |
| [OnStartedRecordingVideoCallback](Windows.WebCam.VideoCapture.OnStartedRecordingVideoCallback.md) | Called when the web camera begins recording the video. |
| [OnStoppedRecordingVideoCallback](Windows.WebCam.VideoCapture.OnStoppedRecordingVideoCallback.md) | Called when the video recording has been saved to the file system. |
| [OnVideoCaptureResourceCreatedCallback](Windows.WebCam.VideoCapture.OnVideoCaptureResourceCreatedCallback.md) | Called when a VideoCapture resource has been created. |
| [OnVideoModeStartedCallback](Windows.WebCam.VideoCapture.OnVideoModeStartedCallback.md) | Called when video mode has been started. |
| [OnVideoModeStoppedCallback](Windows.WebCam.VideoCapture.OnVideoModeStoppedCallback.md) | Called when video mode has been stopped. |
