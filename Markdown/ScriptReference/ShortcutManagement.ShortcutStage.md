---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ShortcutStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ShortcutStage.html"
source_sha256: c2b7cd7d21718f2e30a7ae6a932407ad3b8b22fe60a9bdeb8424721c7efb336b
---

# ShortcutStage

enumeration

## Declaration

```csharp

```

### Description

Represents the stage at which a shortcut action was invoked.

This is used for clutch shortcuts (see [ClutchShortcutAttribute](ShortcutManagement.ClutchShortcutAttribute.md)) to determine if the shortcut action was invoked due to pressing the binding ([Begin](ShortcutManagement.ShortcutStage.Begin.md)) or releasing the binding ([End](ShortcutManagement.ShortcutStage.End.md)).

### Properties

| Property | Description |
| --- | --- |
| [Begin](ShortcutManagement.ShortcutStage.Begin.md) | Represents that a shortcut action has begun. |
| [End](ShortcutManagement.ShortcutStage.End.md) | Represents that a shortcut action has ended. |
