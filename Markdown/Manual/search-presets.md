---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/search-presets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/search-presets.html"
source_sha256: 5c31cc432841d6fcbf37f938815751ef5f13054ff04c4197649da6c9b736ec34
---

# Search presets

The Presets search provider finds presets in your project. [Presets](Presets.md) are assets that you can use to apply identical property settings across multiple components, assets, or settings for projects.

The Project and Asset Database providers can find preset assets, but the Presets provider can search for specific preset types and by preset properties.

## Query syntax

Provider token: `preset:`

Query example: Searches for a preset with the property `flare`.

```
preset: prop:flare
```

## Provider filters

The Presets provider has additional filters in the [visual query builder](search-visual-query.md). This table lists the filters and their textual query equivalents.

| Filter | Search token | Query example | Description |
| --- | --- | --- | --- |
| **Excluded Propertry** | `preset: exclude:<"property">` | `preset: exclude:"m_LocalRotation"` | Find presets with the specified property in their Excluded Properties list. |
| **Preset Property** | `preset: prop:<"property">` | `preset: prop:"m_LocalRotation.z"` | Find presets with the specified property in their Properties list. |
| **Preset Type** | `preset: t:<type>>` | `preset: t:transform` | Find presets of the specific type, such as a transform component. |

## Results

**Search** window tab: **Project**.

## Actions

The context menu for the Presets search provider includes the following actions:

| Action | Description |
| --- | --- |
| **Select** | Open the preset in the **Inspector** and **Project** windows. |
| **Open** | Open the preset in the Unity Editor or an external editor. |
| **Reimport** | For imported presets, reimports the preset from the source file. |
| **Reveal** | Opens the preset in your operating system’s file browser. |
| **Delete** | Deletes the preset. The Unity Editor requests confirmation before deleting. |
| **Copy Path** | Copies the preset’s path relative to your project’s root folder to the clipboard. |
| **Copy GUID** | Copies the preset’s GUID to the clipboard. |
| **Properties** | Opens a **Focused inspector** window for the preset. |

## Additional resources

- [Reusing settings with preset assets](Presets.md)
- [Visual query builder](search-visual-query.md)
- [Textual query references](search-textual-query.md)
- [Activate and deactivate search providers](search-manage-providers.md)
- [Search query operators](search-query-operators.md)
