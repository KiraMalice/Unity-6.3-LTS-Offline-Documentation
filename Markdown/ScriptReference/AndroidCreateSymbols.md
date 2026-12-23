---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidCreateSymbols.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidCreateSymbols.html"
source_sha256: d5ba583169212de4b96a3549b7edf8e10f37de68fe377f527863d494386ec0cd
---

**Method group is Obsolete**

# AndroidCreateSymbols

enumeration

## Declaration

```csharp
Obsolete
```

### Description

Defines the options available for choosing the type of symbol file to create in an Android build.

Use [UserBuildSettings.DebugSymbols.level](Android.UserBuildSettings.DebugSymbols-level.md) instead. The values map to [DebugSymbolLevel](Unity.Android.Types.DebugSymbolLevel.md) as follows:

- `AndroidCreateSymbols.Disabled` corresponds to `DebugSymbolLevel.None`.
- `AndroidCreateSymbols.Public` corresponds to `DebugSymbolLevel.SymbolTable`.
- `AndroidCreateSymbols.Debugging` corresponds to `DebugSymbolLevel.Full`.
