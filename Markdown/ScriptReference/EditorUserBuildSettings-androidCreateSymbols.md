---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-androidCreateSymbols.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-androidCreateSymbols.html"
source_sha256: 570d0ba41ff6a4c809b7413ed4746751a59b689ef63d4ca304412ac658f31b73
---

**Method group is Obsolete**

# [EditorUserBuildSettings](EditorUserBuildSettings.md).androidCreateSymbols

## Declaration

```csharp
Obsolete 

public static AndroidCreateSymbols androidCreateSymbols;
```

### Description

Specifies the type of symbol package to create.

The name of the file containing the symbol package includes the bundle version and bundle version code.
The Library symbols of the chosen type are packed inside the file.
You can use these symbols to symbolicate stack traces or perform source debugging.
Symbolication converts the memory addresses shown in a raw stack trace to the string names in the symbol file.  
  
**Note:** `androidCreateSymbols` is obsolete. Use [UserBuildSettings.DebugSymbols.level](Android.UserBuildSettings.DebugSymbols-level.md) instead.
