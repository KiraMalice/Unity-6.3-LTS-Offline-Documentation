---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.GetScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.GetScene.html"
source_sha256: 3c7e5b81d1e5cbcfa744d9a63960365d5e7addf445fe60ebf1f8e07b34295310
---

# [GameObject](GameObject.md).GetScene

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
Obsolete 


public static SceneManagement.Scene GetScene(int instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceID | The instance ID of the GameObject. |

### Returns

**Scene**
The Scene the GameObject with the specified instance ID is part of.

### Description

Retrieves the Scene which contains the GameObject with the specified instance ID.
