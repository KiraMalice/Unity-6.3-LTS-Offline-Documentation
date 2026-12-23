---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder-root.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder-root.html"
source_sha256: 5a686a8305eabe143661a4ac18492889a30711edd1b0a39d7ee6840124205537
---

# [GameObjectRecorder](Animations.GameObjectRecorder.md).root

## Declaration

```csharp
public GameObject root;
```

### Description

The [GameObject](GameObject.md) root of the animated hierarchy. (Read Only)

The root is set by the constructor (See: [ctor](Animations.GameObjectRecorder-ctor.md)).  
  
You can bind a property from the root, or any of its children. To bind a property, use one of the following methods: [BindComponent](Animations.GameObjectRecorder.BindComponent.md), [BindComponentsOfType](Animations.GameObjectRecorder.BindComponentsOfType.md), [BindAll](Animations.GameObjectRecorder.BindAll.md), or [Bind](Animations.GameObjectRecorder.Bind.md).
