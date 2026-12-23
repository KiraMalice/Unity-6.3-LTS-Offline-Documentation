---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ObjectIdentifier.ToObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ObjectIdentifier.ToObject.html"
source_sha256: aaf54c925e9850800076bc97424e5b0a905114da07c35f92987caa0cf694fe5d
---

# [ObjectIdentifier](Build.Content.ObjectIdentifier.md).ToObject

## Declaration

```csharp
public static Object ToObject(Build.Content.ObjectIdentifier objectId);
```

### Description

Tries to find, load, and return the Object that represents this ObjectIdentifier.

Returns null if the Object cannot be found or loaded. This can happen if the asset that contains the Object identified was deleted or the ObjectIdentifier is invalid.
