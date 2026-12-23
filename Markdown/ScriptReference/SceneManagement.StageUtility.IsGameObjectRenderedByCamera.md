---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.StageUtility.IsGameObjectRenderedByCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.StageUtility.IsGameObjectRenderedByCamera.html"
source_sha256: 81850c37082aebde6cf0d93f22a058f547b02e18a91ec70f0966a08edd38be97
---

# [StageUtility](SceneManagement.StageUtility.md).IsGameObjectRenderedByCamera

## Declaration

```csharp
public static bool IsGameObjectRenderedByCamera(GameObject gameObject,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to check. |
| camera | The camera to check. |

### Returns

**bool**
True if the GameObject is rendered by the camera.

### Description

Is the given GameObject rendered by the given Camera?

This is not related to culling, but simply checks if the stages of the GameObject and camera respectively means that the Camera is able to render the GameObject.
