---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.StrippingInfo.GetReasonsForIncluding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.StrippingInfo.GetReasonsForIncluding.html"
source_sha256: 2c91f0b30ed387205e2556c46cf72bb65a14cd75bfc26e48db5a5e4dd154baa2
---

# [StrippingInfo](Build.Reporting.StrippingInfo.md).GetReasonsForIncluding

## Declaration

```csharp
public IEnumerable<string> GetReasonsForIncluding(string entityName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entityName | The name of an engine module, class, or other entity present in the build. |

### Returns

**IEnumerable<string>**
A list of modules, classes, or other entities that caused the provided entity to be included in the build.

### Description

Returns the list of dependencies or reasons that caused the given entity to be included in the build.

The returned list of strings may include names of components, internal engine objects, other modules, or other human-readable reasons. To obtain further information, you can pass each string back into GetReasonsForIncluding again.  
  
For example, calling GetReasonsForIncluding("Physics Module") may return a list that includes "Rigidbody", and you can then call GetReasonsForIncluding("Rigidbody") to get more information about which Scenes or assets are using the Rigidbody component.
