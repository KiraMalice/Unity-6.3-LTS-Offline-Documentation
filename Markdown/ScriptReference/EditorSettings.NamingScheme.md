---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings.NamingScheme.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings.NamingScheme.html"
source_sha256: d2c8fd22898cf71534acfedbd7c12fce25f29afd67d26eea0181fef5c06e3d8a
---

# NamingScheme

enumeration

## Declaration

```csharp

```

### Description

Which naming scheme to use for duplicated GameObjects.

When a GameObject is duplicated or instantiated, Unity copies the original GameObject's name and appends it with successive numbers. Unity supports several naming schemes, with the default being [EditorSettings.NamingScheme.SpaceParenthesis](EditorSettings.NamingScheme.SpaceParenthesis.md). For example, when a GameObject named "Prefab" its duplicated or instantiated, Unity names it "Prefab (1)", and then "Prefab (2)" if it is duplicated or instantiated again.  
  
Additional resources: [EditorSettings.gameObjectNamingScheme](EditorSettings-gameObjectNamingScheme.md), [EditorSettings.gameObjectNamingDigits](EditorSettings-gameObjectNamingDigits.md).

### Properties

| Property | Description |
| --- | --- |
| [SpaceParenthesis](EditorSettings.NamingScheme.SpaceParenthesis.md) | Adds a space and a number in parenthesis to the name of an instantiated or duplicated GameObject ("Prefab (1)"). |
| [Dot](EditorSettings.NamingScheme.Dot.md) | Adds a dot followed by a number to the name of an instantiated or duplicated GameObject ("Prefab.1"). |
| [Underscore](EditorSettings.NamingScheme.Underscore.md) | Adds an underscore and a number to the name of an instantiated or duplicated GameObject ("Prefab\_1"). |
