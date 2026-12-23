---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.HelpBox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.HelpBox.html"
source_sha256: ab29e12e4e71bb644e9e3ddad5d77413187c439375bd74891faca4996adfb870
---

# [EditorGUI](EditorGUI.md).HelpBox

## Declaration

```csharp
public static void HelpBox(Rect position,
string message,
MessageType type);
```

## Declaration

```csharp
public static void HelpBox(Rect position,
GUIContent content);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to draw the help box within. |
| message | The message text. |
| type | The type of message. |
| content | The message contents. If an image is provided, it will be displayed to the left of the message. The expect image size is 32x32 pixels. |

### Description

Makes a help box with a message to the user.
