---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextField-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextField-ctor.html"
source_sha256: 9f5ceb4bbcb6533585afe7a6f7712e8256909c4c87945180c5e647d9f2389a8b
---

# TextField Constructor

## Declaration

```csharp
public TextField();
```

### Description

Creates a new textfield.

---

## Declaration

```csharp
public TextField(int maxLength,
bool multiline,
bool isPasswordField,
char maskChar);
```

### Parameters

| Parameter | Description |
| --- | --- |
| maxLength | The maximum number of characters this textfield can hold. If -1, there is no limit. |
| multiline | Set this to true to allow multiple lines in the textfield and false if otherwise. |
| isPasswordField | Set this to true to mask the characters and false if otherwise. |
| maskChar | The character used for masking in a password field. |

### Description

Creates a new textfield.

---

## Declaration

```csharp
public TextField(string label);
```

### Description

Creates a new textfield.

---

## Declaration

```csharp
public TextField(string label,
int maxLength,
bool multiline,
bool isPasswordField,
char maskChar);
```

### Parameters

| Parameter | Description |
| --- | --- |
| maxLength | The maximum number of characters this textfield can hold. If -1, there is no limit. |
| multiline | Set this to true to allow multiple lines in the textfield and false if otherwise. |
| isPassword | Set this to true to mask the characters and false if otherwise. |
| maskChar | The character used for masking in a password field. |

### Description

Creates a new textfield.
