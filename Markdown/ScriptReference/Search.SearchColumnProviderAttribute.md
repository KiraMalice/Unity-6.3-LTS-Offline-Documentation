---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchColumnProviderAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchColumnProviderAttribute.html"
source_sha256: 0e50712ffe77928648102b932bb6d8f38b2e4aa03748e4a2ff551691945e7b1a
---

# SearchColumnProviderAttribute

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

The search column provider attribute is used to define new formats for a given column.

Search column formats are equivalent to formats in a spreadsheet application. They define how the data in a column cell is manipulated and displayed.

```csharp
[SearchColumnProvider("Color")]
public static void InitializeColorColumn(SearchColumn column)
{
    column.drawer = args =>
    {
        if (args.value is Color c)
            return EditorGUI.ColorField(args.rect, GUIContent.none, c, showEyedropper: false, showAlpha: true, hdr: false);
        return args.value;
    };
}
```

Here is an example using search column delegates to manipulate the data.

```csharp
[SearchColumnProvider("GameObject/Enabled")]
public static void InitializeObjectReferenceColumn(SearchColumn column)
{
    column.getter = args => GetEnabled(args.item);
    column.drawer = args => DrawEnabled(args);
    column.setter = args => SetEnabled(args);
}
```

### Properties

| Property | Description |
| --- | --- |
| [provider](Search.SearchColumnProviderAttribute-provider.md) | Unique name of the search column provider. |
