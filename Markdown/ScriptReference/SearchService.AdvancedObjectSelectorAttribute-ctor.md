---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.AdvancedObjectSelectorAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.AdvancedObjectSelectorAttribute-ctor.html"
source_sha256: f6d97357be2922be940bdcef0c2c04cb8e3fd9e54d7526605243cd0f187fe407
---

# AdvancedObjectSelectorAttribute Constructor

## Declaration

```csharp
public AdvancedObjectSelectorAttribute(string id,
int defaultPriority,
bool defaultActive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | A unique identifier for this advanced object selector. |
| defaultPriority | The default priority of this advanced object selector. |
| defaultActive | The default active state of this advanced object selector. |

### Description

Registers a method to act as an advanced object selector.

A unique identifier is required when registering a custom advanced object selector. If the identifier is not unique, the advanced object selector is not registered and a warning is displayed in the console. The same identifier must be used by the attribute [AdvancedObjectSelectorValidatorAttribute](SearchService.AdvancedObjectSelectorValidatorAttribute.md) to properly register an advanced object selector. The priority and active state of the advanced object selector can be overriden by users in the **Preferences/Search** settings page.

---

## Declaration

```csharp
public AdvancedObjectSelectorAttribute(string id,
string displayName,
int defaultPriority,
bool defaultActive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | A unique identifier for this advanced object selector. |
| displayName | The display name of this advanced object selector, shown in the **Preferences/Search** settings page. |
| defaultPriority | The default priority of this advanced object selector. |
| defaultActive | The default active state of this advanced object selector. |

### Description

Registers a method to act as an advanced object selector.

A unique identifier is required when registering a custom advanced object selector. If the identifier is not unique, the advanced object selector is not registered and a warning is displayed in the console. The same identifier must be used by the attribute [AdvancedObjectSelectorValidatorAttribute](SearchService.AdvancedObjectSelectorValidatorAttribute.md) to properly register an advanced object selector. The priority and active state of the advanced object selector can be overriden by users in the **Preferences/Search** settings page.
