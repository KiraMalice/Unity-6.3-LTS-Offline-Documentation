---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeChildrenOrderEventArgs-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeChildrenOrderEventArgs-ctor.html"
source_sha256: db2e10bf4099fbbb6939ae3c988ff3a03fe9343d0f4673361d19eeb2828717b2
---

# ChangeChildrenOrderEventArgs Constructor

## Declaration

```csharp
public ChangeChildrenOrderEventArgs(int instanceId,
SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceId | The instance ID of the parent [GameObject](GameObject.md) whose children have been reordered. Note that this is not the instance ID of the [Transform](Transform.md) component. |
| scene | The [Scene](SceneManagement.Scene.md) containing the [GameObject](GameObject.md) whose children were reordered. |

### Description

Constructs a new instance.
