---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.BoundProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.BoundProperty.html"
source_sha256: e4878ca480407c982aefc56985de01712679c642de2eb07bc004fa17a41a938f
---

# BoundProperty

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

A BoundProperty is a safe handle to read and write value in a generic way from any Unity components.

### Static Properties

| Property | Description |
| --- | --- |
| [Null](Animations.BoundProperty.Null.md) | An empty BoundProperty object that does not refer to a property. |

### Properties

| Property | Description |
| --- | --- |
| [index](Animations.BoundProperty-index.md) | The index of this BoundProperty to the internal list of bound properties. |
| [version](Animations.BoundProperty-version.md) | The version of the BoundProperty. |

### Public Methods

| Method | Description |
| --- | --- |
| [CompareTo](Animations.BoundProperty.CompareTo.md) | Compares this BoundProperty to a specific BoundProperty. |
| [Equals](Animations.BoundProperty.Equals.md) | Checks if this BoundProperty equals a specified BoundProperty object. |
| [GetHashCode](Animations.BoundProperty.GetHashCode.md) | Retrieves a unique hash based on this BoundProperty. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Animations.BoundProperty-operator_ne.md) | BoundProperty objects are not equal if they refer to different properties. |
| [operator ==](Animations.BoundProperty-operator_eq.md) | BoundProperty objects are equal if they refer to the same property. |
