---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ObjectIdentifier.CompareTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ObjectIdentifier.CompareTo.html"
source_sha256: b50b64ded9219927af87af53a102939d67ca3236351a19de4b4e45f19158d469
---

# [ObjectIdentifier](Build.Content.ObjectIdentifier.md).CompareTo

## Declaration

```csharp
public int CompareTo(Build.Content.ObjectIdentifier other);
```

### Returns

**int**
The returned value is the comparison result of the guid, local identifier, file type or file path depending on which of these is not equal first when checked in that order.

### Description

Implements the IComparable interface.
