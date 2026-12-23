---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.LoadSceneMode.Single.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.LoadSceneMode.Single.html"
source_sha256: 4dec360707ab8de7c93e9711643f79d9d5c3bca9ead348fcc962cd5e6061514e
---

# [LoadSceneMode](SceneManagement.LoadSceneMode.md).Single

## Declaration

```csharp

```

### Description

Closes all current loaded Scenes
and loads a Scene.

Additional resources: [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md).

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
