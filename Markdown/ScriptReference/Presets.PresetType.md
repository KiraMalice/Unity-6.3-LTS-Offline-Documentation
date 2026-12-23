---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.PresetType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.PresetType.html"
source_sha256: a29ed950e05288cb88b67309ce465c6524a612554607fd5c2363fc578f7aef98
---

# PresetType

struct in
UnityEditor.Presets

## Declaration

```csharp

```

### Description

Stores a type to which a Preset can be applied.

Only classes that inherit from UnityEngine.Object are represented by a PresetType.  
  
This structure is used instead of Type because some native C++ types in Unity are not exposed to managed C# for optimization reasons.

### Public Methods

| Method | Description |
| --- | --- |
| [GetManagedTypeName](Presets.PresetType.GetManagedTypeName.md) | Retrieves a human readable namespace and the name of the target class, regardless of whether it's a managed C# class or a native C++ class. |
| [IsValid](Presets.PresetType.IsValid.md) | Checks whether a PresetType corresponds with a valid native or managed class. |
| [IsValidDefault](Presets.PresetType.IsValidDefault.md) | Checks whether a PresetType can be used within the DefaultPreset system. |
