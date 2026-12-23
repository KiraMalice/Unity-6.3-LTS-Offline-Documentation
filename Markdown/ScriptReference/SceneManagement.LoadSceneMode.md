---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.LoadSceneMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.LoadSceneMode.html"
source_sha256: 61425f48428e8009d3ad72ec895e688b569cda01c34fa0def591419bccbd1f90
---

# LoadSceneMode

enumeration

## Declaration

```csharp

```

### Description

Used when loading a Scene in a player.

Use LoadSceneMode to choose what type of Scene loads when using [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md). The available modes are Single and Additive.  
  
Single mode loads a standard Unity Scene which then appears on its own in the Hierarchy window. Additive loads a Scene which appears in the Hierarchy window while another is active.

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        //This displays a Button on the screen at position (20,30), width 150 and height 50. The button’s text reads the last parameter. Press this for the SceneManager to load the Scene.
        if (GUI.Button(new Rect(20, 30, 150, 30), "Other Scene Single"))
        {
            //The SceneManager loads your new Scene as a single Scene (not overlapping). This is Single mode.
            SceneManager.LoadScene("YourScene", LoadSceneMode.Single);
        }

        //Whereas pressing this Button loads the Additive Scene.
        if (GUI.Button(new Rect(20, 60, 150, 30), "Other Scene Additive"))
        {
            //SceneManager loads your new Scene as an extra Scene (overlapping the other). This is Additive mode.
            SceneManager.LoadScene("YourScene", LoadSceneMode.Additive);
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Single](SceneManagement.LoadSceneMode.Single.md) | Closes all current loaded Scenes and loads a Scene. |
| [Additive](SceneManagement.LoadSceneMode.Additive.md) | Adds the Scene to the current loaded Scenes. |
