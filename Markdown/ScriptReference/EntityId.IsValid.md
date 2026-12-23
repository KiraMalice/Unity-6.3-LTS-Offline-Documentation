---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId.IsValid.html"
source_sha256: ed4723b6e3227b759bae12a897f144ffae22327dd208135dd8161bed16f2ce0c
---

# [EntityId](EntityId.md).IsValid

## Declaration

```csharp
public bool IsValid();
```

### Returns

**bool**
True if this EntityId is valid; otherwise, false.

### Description

Determines whether this EntityId is set to a value other than [None](EntityId.None.md).

A valid `EntityId` isn't necessarily the identifier of an object that is currently loaded. To check whether the identified object is loaded, use `Resources.EntityIdIsValid`.
