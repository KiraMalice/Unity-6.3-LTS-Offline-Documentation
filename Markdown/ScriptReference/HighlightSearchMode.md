---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HighlightSearchMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HighlightSearchMode.html"
source_sha256: c2c35b7af24e4e993b14b59f4e7b76170cdef08cc8efdb1f2a660158727facfe
---

# HighlightSearchMode

enumeration

## Declaration

```csharp

```

### Description

Used to specify how to find a given element in the editor to highlight.

Let's consider various approaches to highlighting the Scale control in the Transform component.  
  
Using the [HighlightSearchMode.PrefixLabel](HighlightSearchMode.PrefixLabel.md) mode you can specify the label text "Scale" as the identifier to highlight the entire Scale control with both label and all three number fields included. This mode can't be used if you want to only highlight the X component of the Scale control. Since the label text of the X component is simply "X", you would get the X component of the Position control instead if you attempted that. The [HighlightSearchMode.PrefixLabel](HighlightSearchMode.PrefixLabel.md) mode works for any control that uses [EditorGUI.PrefixLabel](EditorGUI.PrefixLabel.md) or [EditorGUI.HandlePrefixLabel](EditorGUI.HandlePrefixLabel.md).  
  
If you use the [HighlightSearchMode.Content](HighlightSearchMode.Content.md) mode to search for the text "Scale", only the label itself will be highlighted. This mode can highlight what corresponds to a single [GUIStyle.Draw](GUIStyle.Draw.md) call and hence cannot highlight composite controls. It is particularly useful for highlighting buttons.  
  
The [HighlightSearchMode.Identifier](HighlightSearchMode.Identifier.md) mode searches for rects explicitly marked to be highlightable using the [Highlighter.HighlightIdentifier](Highlighter.HighlightIdentifier.md) function. This is for example done for all controls that uses the [SerializedProperty](SerializedProperty.md) system, using the [SerializedProperty.propertyPath](SerializedProperty-propertyPath.md) as the identifier. This means you could use this mode to highlight the X component of the Scale control by searching for "m\_LocalScale.x".  
  
The [HighlightSearchMode.Auto](HighlightSearchMode.Auto.md) mode searches using all the above modes and can be used in most cases. Searching for "Scale" using this mode will highlight the entire Scale control rather than just the label, since the PrefixLabel handling is hit before the [GUIStyle.Draw](GUIStyle.Draw.md) call of the label.  
  
Additional resources: [Highlighter](Highlighter.md).

### Properties

| Property | Description |
| --- | --- |
| [None](HighlightSearchMode.None.md) | Highlights nothing. |
| [Auto](HighlightSearchMode.Auto.md) | Highlights the first element found using any of the search modes. |
| [Identifier](HighlightSearchMode.Identifier.md) | Highlights an element with a given identifier text. |
| [PrefixLabel](HighlightSearchMode.PrefixLabel.md) | Highlights an entire editor control using its label text as identifier. |
| [Content](HighlightSearchMode.Content.md) | Highlights an element containing text using the text as identifier. |
