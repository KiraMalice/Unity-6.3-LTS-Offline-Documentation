---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder.BindAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder.BindAll.html"
source_sha256: aef19e4500f1eb9760316ea64276828ca29d28cbb208a733da9b06b9a66f847c
---

# [GameObjectRecorder](Animations.GameObjectRecorder.md).BindAll

## Declaration

```csharp
public void BindAll(GameObject target,
bool recursive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | [root](Animations.GameObjectRecorder-root.md) or any of its children. |
| recursive | Binds also all the **target**'s children properties when set to `true`. |

### Description

Adds bindings for all of **target**'s properties, and also for all the **target**'s children if **recursive** is `true`.
