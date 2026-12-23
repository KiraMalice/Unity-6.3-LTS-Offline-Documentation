---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.ClearCookieCache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.ClearCookieCache.html"
source_sha256: 5dcef937efe0d8aab3cf8ef12193ef0d8b1892c6accfd0d3fd18ef3ca63b2fa8
---

# [UnityWebRequest](Networking.UnityWebRequest.md).ClearCookieCache

## Declaration

```csharp
public static void ClearCookieCache();
```

## Declaration

```csharp
public static void ClearCookieCache(Uri uri);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uri | An optional URL to define which cookies are removed. Only cookies that apply to this URL are removed from the cache. |

### Description

Clears stored cookies from the cache.

The cookie cache exists only in the current game session and will clear the next time the game is launched, except when the below exceptions apply.  
  
This method allows you to remove cookies from the cache. If you don't specify an argument, the method removes all cookies in the cache. If you do specify a string argument, the method only removes the cookies that apply to the given URL.  
  
Exceptions:

- iOS has a built-in cookie cache provided by the system, which persists across game sessions. This method removes cookies from that built-in cache.
- On the Web Platform, cookies are managed by the browser and can't be removed, so this method doesn't do anything.
