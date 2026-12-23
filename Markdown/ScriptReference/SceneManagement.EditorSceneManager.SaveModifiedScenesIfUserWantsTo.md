---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SaveModifiedScenesIfUserWantsTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SaveModifiedScenesIfUserWantsTo.html"
source_sha256: 1f171958e8e25b7b539f1fb6325f6f5cd7ffc7935dd096281bcc9eb05da942ab
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SaveModifiedScenesIfUserWantsTo

## Declaration

```csharp
public static bool SaveModifiedScenesIfUserWantsTo(Scene[] scenes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scenes | Scenes that should be saved if they are modified. |

### Returns

**bool**
Returns true if the user clicked **Save** or **Don't Save** to indicate that that it is ok to close the input scenes after the dialog closes. Returns false if the user clicked **Cancel** to abort.

### Description

Asks whether the modfied input Scenes should be saved.

In some cases, you might want to call this before opening another Scene or creating a new Scene.
A return value of true indicates that you may continue.
A return value of false indicates that the user cancelled the operation and you should not Open another Scene.
