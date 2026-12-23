---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeRootOrderEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeRootOrderEventArgs-ctor.html"
source_sha256: 63a4d06f141f76f4a0836fba64038d9dc4685a37cf93dfc6d3331b5270c89485
---

# ChangeRootOrderEventArgs Constructor

## Declaration

```csharp
public ChangeRootOrderEventArgs(int instanceId,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceId | The instance ID of the [GameObject](GameObject.md) being reordered. Note that this is not the instance ID of the [Transform](Transform.md) component. |
| scene | The [Scene](SceneManagement.Scene.md) containing the [GameObject](GameObject.md) whose root order index was changed. |

### Description

Constructs a new instance.
