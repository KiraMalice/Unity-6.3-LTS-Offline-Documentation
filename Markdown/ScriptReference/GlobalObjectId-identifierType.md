---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId-identifierType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId-identifierType.html"
source_sha256: f24e970c1c9ecd24ae7a7f0a981ada91815f1bc3fe461541e7ae6303c0106bc3
---

# [GlobalObjectId](GlobalObjectId.md).identifierType

## Declaration

```csharp
public int identifierType;
```

### Description

The identifier type of the referenced object, represented as an integer.

`{i}` is the identifier type represented by one of the following integers:  
  
0 = Null  
1 = Imported asset  
2 = Scene object  
3 = Source asset  
4 = Built-in asset  
  
The `identifierType` constitutes the `{i}` element in the string representation of a `GlobalObjectId`, the format of which is:  
  
`GlobalObjectId_V1-{i}-{a}-{l}-{p}`
