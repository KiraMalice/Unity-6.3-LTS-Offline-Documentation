---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder.TakeSnapshot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder.TakeSnapshot.html"
source_sha256: f63125aff253f900b630c5626c9774449be49114d761df1f2b96a36a6d8a8a28
---

# [GameObjectRecorder](Animations.GameObjectRecorder.md).TakeSnapshot

## Declaration

```csharp
public void TakeSnapshot(float dt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dt | Delta time. |

### Description

Forwards the animation by **dt** seconds, then record the values of the added bindings.

To add bindings, use the bindings methods: [BindComponent](Animations.GameObjectRecorder.BindComponent.md), [BindComponentsOfType](Animations.GameObjectRecorder.BindComponentsOfType.md), [BindAll](Animations.GameObjectRecorder.BindAll.md), or [Bind](Animations.GameObjectRecorder.Bind.md).  
  
Note that **dt** is not added the first time this function is called so that the clip will start at 0.0f. This means the forwarding only starts on the subsequent calls.
