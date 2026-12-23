---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Types.DebugSymbolLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Types.DebugSymbolLevel.html"
source_sha256: 502e17ca8b38c250437275d2f419778bf86992b8849fc7b7f664d3210258ff09
---

# DebugSymbolLevel

enumeration

## Declaration

```csharp

```

### Description

Options for specifying the type of debug metadata to include in debug symbol files.

You can either include a symbol table that translates active memory addresses into method names, or complete debugging information for in-depth debugging.  
  
Additional resources: [UserBuildSettings.DebugSymbols.level](Android.UserBuildSettings.DebugSymbols-level.md), [debugSymbolLevel](https://developer.android.com/reference/tools/gradle-api/7.3/com/android/build/api/dsl/Ndk#debugSymbolLevel())

### Properties

| Property | Description |
| --- | --- |
| [None](Unity.Android.Types.DebugSymbolLevel.None.md) | Unity does not include native debug metadata in the application build. |
| [SymbolTable](Unity.Android.Types.DebugSymbolLevel.SymbolTable.md) | The generated debug symbol files include only symbol table section. |
| [Full](Unity.Android.Types.DebugSymbolLevel.Full.md) | The generated debug symbol files include detailed debugging information and symbol tables. |
