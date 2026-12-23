---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ShortcutArguments-context.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ShortcutArguments-context.html"
source_sha256: f906e197fd614175c4c1ff5d86b806f7fcbbdc232fa52aac72bf93fed48d6c81
---

# [ShortcutArguments](ShortcutManagement.ShortcutArguments.md).context

## Declaration

```csharp
public object context;
```

### Description

Instance of the context in which the shortcut was triggered.

If the triggered shortcut was registered with a context of type [EditorWindow](EditorWindow.md) then `context` will be the instance of the [EditorWindow](EditorWindow.md) in which the shortcut was triggered.
