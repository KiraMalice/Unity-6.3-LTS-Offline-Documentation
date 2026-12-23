---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextAreaAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextAreaAttribute-ctor.html"
source_sha256: c89efc46584e19f6b1872a0be34306e57979c35caf7a19bcd842f70139df1c66
---

# TextAreaAttribute Constructor

## Declaration

```csharp
public TextAreaAttribute();
```

## Declaration

```csharp
public TextAreaAttribute(int minLines,
int maxLines);
```

### Parameters

| Parameter | Description |
| --- | --- |
| minLines | The minimum amount of lines the text area will use. |
| maxLines | The maximum amount of lines the text area can show before it starts using a scrollbar. |

### Description

Attribute to make a string be edited with a height-flexible and scrollable text area.
