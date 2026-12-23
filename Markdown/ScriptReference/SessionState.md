---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SessionState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SessionState.html"
source_sha256: b098ea60a2f09a320abf21d84cb5e391239090851149c10f7d0fd54433b83546
---

# SessionState

class in
UnityEditor

## Declaration

```csharp

```

### Description

SessionState is a Key-Value Store intended for storing and retrieving Editor session state that should survive assembly reloading.

The state information stored in SessionState is cleared when Unity exits. For storing state information that should be persistent across Unity Editor sessions use [EditorPrefs](EditorPrefs.md).

### Static Methods

| Method | Description |
| --- | --- |
| [EraseBool](SessionState.EraseBool.md) | Erase a Boolean entry in the key-value store. |
| [EraseFloat](SessionState.EraseFloat.md) | Erase a Float entry in the key-value store. |
| [EraseInt](SessionState.EraseInt.md) | Erase an Integer entry in the key-value store. |
| [EraseIntArray](SessionState.EraseIntArray.md) | Erase an Integer array entry in the key-value store. |
| [EraseString](SessionState.EraseString.md) | Erase a String entry in the key-value store. |
| [EraseVector3](SessionState.EraseVector3.md) | Erase a Vector3 entry in the key-value store. |
| [GetBool](SessionState.GetBool.md) | Retrieve a Boolean value. |
| [GetFloat](SessionState.GetFloat.md) | Retrieve a Float value. |
| [GetInt](SessionState.GetInt.md) | Retrieve an Integer value. |
| [GetIntArray](SessionState.GetIntArray.md) | Retrieve an Integer array. |
| [GetString](SessionState.GetString.md) | Retrieve a String value. |
| [GetVector3](SessionState.GetVector3.md) | Retrieve a Vector3. |
| [SetBool](SessionState.SetBool.md) | Store a Boolean value. |
| [SetFloat](SessionState.SetFloat.md) | Store a Float value. |
| [SetInt](SessionState.SetInt.md) | Store an Integer value. |
| [SetIntArray](SessionState.SetIntArray.md) | Store an Integer array. |
| [SetString](SessionState.SetString.md) | Store a String value. |
| [SetVector3](SessionState.SetVector3.md) | Store a Vector3. |
