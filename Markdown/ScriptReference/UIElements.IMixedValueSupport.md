---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IMixedValueSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IMixedValueSupport.html"
source_sha256: 186120a1c8febe90f7396090bf57d2e10b6a19e6d6d26a1c889fb751096dd9fb
---

# IMixedValueSupport

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

An interface that allows value fields to visually represent a mixed value.

A mixed value refers to a situation where a value field is editing more than one value at a time.
For example, when selecting multiple objects and editing the selection in the Inspector window,
selected objects may have different values for the same property.
This situation requires value fields to implement their own logic for supporting this situation.

### Properties

| Property | Description |
| --- | --- |
| [showMixedValue](UIElements.IMixedValueSupport-showMixedValue.md) | Indicates whether to enable the mixed value state on the value field. |
