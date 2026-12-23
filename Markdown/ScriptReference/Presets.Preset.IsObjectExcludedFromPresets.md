---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.Preset.IsObjectExcludedFromPresets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.Preset.IsObjectExcludedFromPresets.html"
source_sha256: 3b076639344546d8c68d18902bb7f96c7cb91beab90a7410e620f277f936c418
---

**Method group is Obsolete**

# [Preset](Presets.Preset.md).IsObjectExcludedFromPresets

## Declaration

```csharp
Obsolete 


public static bool IsObjectExcludedFromPresets(Object target);
```

### Description

Returns true if this Object is not available in the Preset system.

Creating a Preset using an Object that is Excluded from Preset will reset in an invalid Preset (Preset.IsValid() == false) and will not be usable to ApplyTo or UpdateProperties with any type of Object.
