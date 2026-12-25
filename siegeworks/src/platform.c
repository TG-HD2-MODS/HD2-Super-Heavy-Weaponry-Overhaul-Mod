/* Files and keys. The player's own list is kept outside the mod's folder: a file in there would count as a different mod in co-op. */
#include "works.h"
#ifdef _WIN32
#include <windows.h>
#define PATH_SIZE 1200
static FILE* OpenIn(const char* folder, const char* file)
{
    wchar_t path[PATH_SIZE];
    char joined[PATH_SIZE];
    if (snprintf(joined, sizeof joined, "%s\\%s", folder, file) >= (int)sizeof joined) return NULL;
    return MultiByteToWideChar(CP_UTF8, 0, joined, -1, path, PATH_SIZE) > 0 ? _wfopen(path, L"rb") : NULL;
}
static FILE* OpenOff(void) /* the path is never logged: it holds the player's Windows name */
{
    wchar_t base[PATH_SIZE - 64], path[PATH_SIZE];
    DWORD n = GetEnvironmentVariableW(L"LOCALAPPDATA", base, PATH_SIZE - 64);
    if (n == 0 || n >= PATH_SIZE - 64) return NULL;
    _snwprintf(path, PATH_SIZE, L"%ls\\HellForgeSiegeworks\\off.txt", base);
    return _wfopen(path, L"rb");
}
int KeyDown(int key)
{
    DWORD process = 0;
    HWND front = GetForegroundWindow();
    if (front == NULL || GetWindowThreadProcessId(front, &process) == 0 || process != GetCurrentProcessId()) return 0;
    return (GetAsyncKeyState(key) & 0x8000) != 0;
}
#else /* the tests */
static FILE* OpenIn(const char* folder, const char* file)
{
    char joined[1200];
    return snprintf(joined, sizeof joined, "%s/%s", folder, file) < (int)sizeof joined ? fopen(joined, "rb") : NULL;
}
static FILE* OpenOff(void) { const char* base = getenv("LOCALAPPDATA"); return base != NULL ? OpenIn(base, "off.txt") : NULL; }
int g_test_key;
int KeyDown(int key) { return key == g_test_key; }
#endif

static char* ReadAll(FILE* f, size_t most)
{
    char* text = f != NULL ? malloc(most + 1) : NULL;
    size_t n = text != NULL ? fread(text, 1, most + 1, f) : 0;
    if (f != NULL) fclose(f);
    if (text == NULL || n > most) { free(text); return NULL; }
    text[n] = 0;
    return text;
}
char* ReadText(const char* folder, const char* file, size_t most) { return ReadAll(OpenIn(folder, file), most); }
char* ReadOff(void) { return ReadAll(OpenOff(), 65536); }
