---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.IncrementCurrentGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.IncrementCurrentGroup.html"
source_sha256: bef46ec839f7703d1c3ff42b0e92007d95642cd1eb361e3bf55ff0bbafc9dbe8
---

# [Undo](Undo.md).IncrementCurrentGroup

## Declaration

```csharp
public static void IncrementCurrentGroup();
```

### Description

Unity automatically groups undo operations by the current group index.

The current group is automatically incremented based on events eg. mouse down events, executing a menu item increments the current group. But sometimes it is necessary to manually group undo operations.
