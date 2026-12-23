---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AsyncOperation-allowSceneActivation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AsyncOperation-allowSceneActivation.html"
source_sha256: 413f576ac920a04f720459f53b848537e0494e0a8a335e2c452c3dead5f7d9f5
---

# [AsyncOperation](AsyncOperation.md).allowSceneActivation

## Declaration

```csharp
public bool allowSceneActivation;
```

### Description

Allows a scene to be activated as soon as it's ready.

You can use this with [SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) to delay the activation of the scene and the unloading of the previous one.  
  
When `allowSceneActivation` is false, Unity stops [AsyncOperation.progress](AsyncOperation-progress.md) at 0.9, and [AsyncOperation.isDone](AsyncOperation-isDone.md) remains false. When [AsyncOperation.allowSceneActivation](AsyncOperation-allowSceneActivation.md) is true, [AsyncOperation.isDone](AsyncOperation-isDone.md) can complete. While [AsyncOperation.isDone](AsyncOperation-isDone.md) is false, the [AsyncOperation](AsyncOperation.md) queue is stalled. For example, if one [AsyncOperation.allowSceneActivation](AsyncOperation-allowSceneActivation.md) is set to false, and another [AsyncOperation](AsyncOperation.md) (for example, [SceneManager.UnloadSceneAsync](SceneManagement.SceneManager.UnloadSceneAsync.md)) initializes, Unity doesn't call the second operation until the first [AsyncOperation.allowSceneActivation](AsyncOperation-allowSceneActivation.md) becomes true.  
  
It's recommended to set and use [AsyncOperation.allowSceneActivation](AsyncOperation-allowSceneActivation.md) in coroutines, although you can do so from any context where you can hold a valid reference to the operation until it completes. Don't attempt to do so from a lifecycle callback like [MonoBehaviour.Awake](MonoBehaviour.Awake.md), which only runs once, synchronously, on object initialization.

```csharp
//This script lets you load a Scene asynchronously. It uses an asyncOperation to calculate the progress and outputs the current progress to Text (could also be used to make progress bars).

//Attach this script to a GameObject
//Create a Button (Create>UI>Button) and a Text GameObject (Create>UI>Text) and attach them both to the Inspector of your GameObject
//In Play Mode, press your Button to load the Scene, and the Text changes depending on progress. Press the space key to activate the Scene.
//Note: The progress may look like it goes straight to 100% if your Scene doesn’t have a lot to load.

using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

public class AsyncOperationProgressExample : MonoBehaviour
{
    public Text m_Text;
    public Button m_Button;

    void Start()
    {
        //Call the LoadButton() function when the user clicks this Button
        m_Button.onClick.AddListener(LoadButton);
    }

    void LoadButton()
    {
        //Start loading the Scene asynchronously and output the progress bar
        StartCoroutine(LoadScene());
    }

    IEnumerator LoadScene()
    {
        yield return null;

        //Begin to load the Scene you specify
        AsyncOperation asyncOperation = SceneManager.LoadSceneAsync("Scene3");
        //Don't let the Scene activate until you allow it to
        asyncOperation.allowSceneActivation = false;
        Debug.Log("Pro :" + asyncOperation.progress);
        //When the load is still in progress, output the Text and progress bar
        while (!asyncOperation.isDone)
        {
            //Output the current progress
            m_Text.text = "Loading progress: " + (asyncOperation.progress * 100) + "%";

            // Check if the load has finished
            if (asyncOperation.progress >= 0.9f)
            {
                //Change the Text to show the Scene is ready
                m_Text.text = "Press the space bar to continue";
                //Wait to you press the space key to activate the Scene
                if (Input.GetKeyDown(KeyCode.Space))
                    //Activate the Scene
                    asyncOperation.allowSceneActivation = true;
            }

            yield return null;
        }
    }
}
```
