---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RangeInt-end.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RangeInt-end.html"
source_sha256: 5e4aeb1f79b4d10390bd5b7e81869970c437061ba040c3bb7808ae016fa9117e
---

# [RangeInt](RangeInt.md).end

## Declaration

```csharp
public int end;
```

### Description

The end index of the range (not inclusive).

Calculated by adding [length](RangeInt-length.md) to [start](RangeInt-start.md) (for instance, if you have a string “abcdef” and you care about “cde”, then this value is (start) 2 + (length) 3 = 5).
