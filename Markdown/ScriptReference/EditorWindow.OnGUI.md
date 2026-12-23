---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.OnGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.OnGUI.html"
source_sha256: bf1e9655b6db51452dc895a1c6a49d75198813136e9957db3a61a8b813009572
---

# [EditorWindow](EditorWindow.md).OnGUI()

## Declaration

```csharp

```

### Description

Implement your own editor GUI here.

![](../../StaticFiles/ScriptRefImages/SimpleRecorder.png)
  
*Use OnGUI to draw all the controls of your window.*

```csharp
// A simple script that saves frames from the Game view when in Play mode.
//
// You can put the frames together later to create a video.
// The frames are saved in the project, at the same level of the project hierarchy as the Assets folder.

using UnityEngine;
using UnityEditor;

public class SimpleRecorder : EditorWindow
{
    string fileName = "FileName";

    string status = "Idle";
    string recordButton = "Record";
    bool recording = false;
    float lastFrameTime = 0.0f;
    int capturedFrame = 0;

    [MenuItem("Example/Simple Recorder")]
    static void Init()
    {
        SimpleRecorder window =
            (SimpleRecorder)EditorWindow.GetWindow(typeof(SimpleRecorder));
    }

    void OnGUI()
    {
        fileName = EditorGUILayout.TextField("File Name:", fileName);

        if (GUILayout.Button(recordButton))
        {
            if (recording)  //recording
            {
                status = "Idle...";
                recordButton = "Record";
                recording = false;
            }
            else     // idle
            {
                capturedFrame = 0;
                recordButton = "Stop";
                recording = true;
            }
        }
        EditorGUILayout.LabelField("Status: ", status);
    }

    void Update()
    {
        if (recording)
        {
            if (EditorApplication.isPlaying && !EditorApplication.isPaused)
            {
                RecordImages();
                Repaint();
            }
            else
                status = "Waiting for Editor to Play";
        }
    }

    void RecordImages()
    {
        if (lastFrameTime < Time.time + (1 / 24f)) // 24fps
        {
            status = "Captured frame " + capturedFrame;
            ScreenCapture.CaptureScreenshot(fileName + " " + capturedFrame + ".png");
            capturedFrame++;
            lastFrameTime = Time.time;
        }
    }
}
```
