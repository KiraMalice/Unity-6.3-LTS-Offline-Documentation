---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ObjectIdResult-idToObjectMapping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ObjectIdResult-idToObjectMapping.html"
source_sha256: 233df0c2d3a3d1320410c400fb6cb15b317f3a5ed6b9ff94315bba8792015b07
---

# [ObjectIdResult](Rendering.ObjectIdResult.md).idToObjectMapping

## Declaration

```csharp
public Object[] idToObjectMapping;
```

### Description

An array of Objects that can be used to deterimine the object at each pixel in ObjectIdRequest.\_destination, first by decoding colors from ObjectIdRequest.\_destination to an index using [ObjectIdResult.DecodeIdFromColor](Rendering.ObjectIdResult.DecodeIdFromColor.md), and then by looking up this index in this array.
