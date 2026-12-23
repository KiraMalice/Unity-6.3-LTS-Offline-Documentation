---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-timeSinceLevelLoad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-timeSinceLevelLoad.html"
source_sha256: 28833468f1c09eeb44845bfef71ec502874593a0af0e063f149534aeed54cf1b
---

# [Time](Time.md).timeSinceLevelLoad

## Declaration

```csharp
public static float timeSinceLevelLoad;
```

### Description

The time in seconds since the last non-additive scene finished loading (Read Only).

This behaves in the same way as [Time.time](Time-time.md) with a negative offset. `Time.timeSinceLevelLoad` increases based on scaled time (the same clock as [Time.time](Time-time.md)). For example, if you set [Time.timeScale](Time-timeScale.md) to `0.5f`, it advances at half speed, and if you set [Time.timeScale](Time-timeScale.md) to `0f` (pause), it stops increasing.  
  
 For greater precision, use [Time.timeSinceLevelLoadAsDouble](Time-timeSinceLevelLoadAsDouble.md) instead.

```csharp
//Attach this script to a GameObject
//Create a Button (Create>UI>Button) and a Text GameObject (Create>UI>Text)
//Click on the GameObject and attach the Button and Text in the fields in the Inspector

//This script outputs the time since the last level load. It also allows you to load a new Scene by pressing the Button. When this new Scene loads, the time resets and updates.

using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

public class TimeSinceLevelLoad : MonoBehaviour
{
    public Button m_MyButton;
    public Text m_MyText;

    void Awake()
    {
        // Don't destroy the GameObject when loading a new Scene
        DontDestroyOnLoad(gameObject);
        // Make sure the Canvas isn't deleted so the UI stays on the Scene load
        DontDestroyOnLoad(GameObject.Find("Canvas"));

        if (m_MyButton != null)
            // Add a listener to call the LoadSceneButton function when the Button is clicked
            m_MyButton.onClick.AddListener(LoadSceneButton);
    }

    void Update()
    {
        // Output the time since the Scene loaded to the screen using this label
        m_MyText.text = "Time Since Loaded : " + Time.timeSinceLevelLoad;
    }

    void LoadSceneButton()
    {
        // Press this Button to load another Scene
        // Load the Scene named "Scene2"
        SceneManager.LoadScene("Scene2");
    }
}
```
