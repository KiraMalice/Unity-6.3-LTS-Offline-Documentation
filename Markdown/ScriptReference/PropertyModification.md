---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyModification.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyModification.html"
source_sha256: 55aab83dbad4ee533450a0d3208188924a5df35ca2e48dac81813912cb53188a
---

# PropertyModification

class in
UnityEditor

## Declaration

```csharp

```

### Description

Defines a single modified property.

Used by the Prefab system to track any changes applied to an instance.

### Properties

| Property | Description |
| --- | --- |
| [objectReference](PropertyModification-objectReference.md) | The value being applied when it is an object reference (which can not be represented as a string). |
| [propertyPath](PropertyModification-propertyPath.md) | Property path of the property being modified (Matches as SerializedProperty.propertyPath). |
| [target](PropertyModification-target.md) | The object whose serialized property is being modified. |
| [value](PropertyModification-value.md) | String form of the value being applied for non-object-reference properties. |
