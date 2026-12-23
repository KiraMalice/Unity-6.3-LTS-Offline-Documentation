---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorToolContext.GetAdditionalToolTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorToolContext.GetAdditionalToolTypes.html"
source_sha256: 3c35dee603eb1b7a679b9eee36b59607902668882c9f02b2482e8c8722d6da7d
---

# [EditorToolContext](EditorTools.EditorToolContext.md).GetAdditionalToolTypes

## Declaration

```csharp
public IEnumerable<Type> GetAdditionalToolTypes();
```

### Returns

**IEnumerable<Type>**
A collection of [EditorTool](EditorTools.EditorTool.md) types.

### Description

Get an additional collection of tools to display in the same category as the built-in transform tools.

Implementation of this method is optional, the default value is to return an empty collection.
