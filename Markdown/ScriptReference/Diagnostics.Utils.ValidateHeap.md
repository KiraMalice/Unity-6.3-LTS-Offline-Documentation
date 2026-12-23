---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Diagnostics.Utils.ValidateHeap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Diagnostics.Utils.ValidateHeap.html"
source_sha256: cf93f4e8531b2746236a3b6ff37ef83654b284bd1cfed5474184f08a9c5577f8
---

# [Utils](Diagnostics.Utils.md).ValidateHeap

## Declaration

```csharp
public static void ValidateHeap();
```

### Description

Scans the managed heap to check for corrupted objects.

This function only works when you use the Mono scripting backend. If this function discovers a corrupted object, the editor log displays a callstack and the Editor crashes, either through a fatal native assert or an access violation within Mono. Use this function to find memory corruption closer to when it occurs.
