---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeGameObjectOrComponentPropertiesEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeGameObjectOrComponentPropertiesEventArgs-ctor.html"
source_sha256: 5d08a0e209de55ed0a0457b23c711a6fea1f35af10d976aeeb5f400650dc56c1
---

# ChangeGameObjectOrComponentPropertiesEventArgs Constructor

## Declaration

```csharp
public ChangeGameObjectOrComponentPropertiesEventArgs(int instanceId,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceId | The instance ID of the modified [GameObject](GameObject.md) or [Component](Component.md). |
| scene | The [Scene](SceneManagement.Scene.md) that contains the [GameObject](GameObject.md) associated with the change. If a [Component](Component.md) is changed, this is the [GameObject](GameObject.md) to which the component belongs. |

### Description

Constructs a new instance.
