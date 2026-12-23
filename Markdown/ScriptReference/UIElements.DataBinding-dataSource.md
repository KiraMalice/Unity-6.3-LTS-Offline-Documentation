---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DataBinding-dataSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DataBinding-dataSource.html"
source_sha256: d108e1b4ef3a1bba4684d9a187a4598d420bfbecb69e829cd14697202d1147ce
---

# [DataBinding](UIElements.DataBinding.md).dataSource

## Declaration

```csharp
public object dataSource;
```

### Description

Object that serves as a local source for the binding, and is particularly useful when the data source is not
part of the UI hierarchy, such as a static localization table. If this object is null, the binding resolves
the data source using its normal resolution method.

Using a local source does not prevent children of the target from using the hierarchy source.
