---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.UserBuildSettings.DebugSymbols-level.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.UserBuildSettings.DebugSymbols-level.html"
source_sha256: 81d0fbef4cd4ee8f7becb8635f15fbce1f25cf3b05430f576a1b2b83ca69a6ea
---

# [UserBuildSettings.DebugSymbols](Android.UserBuildSettings.DebugSymbols.md).level

## Declaration

```csharp
public static Unity.Android.Types.DebugSymbolLevel level;
```

### Description

Specifies the type of debug metadata to include in the symbol files.

You can choose to include either a symbol table that translates active memory addresses into method names, or complete debugging information for in-depth debugging.

```csharp
using UnityEditor.Android;
using Unity.Android.Types;

public class Settings
{
    public void Setup()
    {
        UserBuildSettings.DebugSymbols.level = DebugSymbolLevel.SymbolTable;
    }
}
```
