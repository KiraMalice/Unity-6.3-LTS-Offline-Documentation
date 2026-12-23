---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.HelpBox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.HelpBox.html"
source_sha256: 9cd2f6bccf27c3ecc769feeb0044aa4bc3eafa510f0fc0231aaaba2815d42191
---

# [EditorGUILayout](EditorGUILayout.md).HelpBox

## Declaration

```csharp
public static void HelpBox(string message,
MessageType type);
```

## Declaration

```csharp
public static void HelpBox(GUIContent content,
bool wide);
```

## Declaration

```csharp
public static void HelpBox(string message,
MessageType type,
bool wide);
```

### Parameters

| Parameter | Description |
| --- | --- |
| message | The message text. |
| type | The type of message. |
| wide | If true, the box will cover the whole width of the window; otherwise it will cover the controls part only. |
| content | The message contents. If an image is provided, it will be displayed to the left of the message. The expect image size is 32x32 pixels. |

### Description

Make a help box with a message to the user.
