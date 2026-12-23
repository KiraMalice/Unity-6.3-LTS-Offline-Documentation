---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.StageUtility.GetStageHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.StageUtility.GetStageHandle.html"
source_sha256: ea8e77dc301556d4325f218c209684c60a35733803734ff6a59eab70c02cc43b
---

# [StageUtility](SceneManagement.StageUtility.md).GetStageHandle

## Declaration

```csharp
public static SceneManagement.StageHandle GetStageHandle(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to find the stage of. |

### Returns

**StageHandle**
The stage of the GameObject.

### Description

Get the stage in which the given GameObject exists.

---

## Declaration

```csharp
public static SceneManagement.StageHandle GetStageHandle(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene to find the stage of. |

### Returns

**StageHandle**
The stage of the Scene.

### Description

Get the stage in which the given Scene exists.
