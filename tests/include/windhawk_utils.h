using CB=LRESULT(CALLBACK*)(HWND,UINT,WPARAM,LPARAM,DWORD_PTR);
namespace WindhawkUtils {
bool SetWindowSubclassFromAnyThread(HWND,CB,DWORD_PTR);
bool RemoveWindowSubclassFromAnyThread(HWND,CB);
}
void Wh_Log(const wchar_t*,...);
int Wh_GetIntSetting(const wchar_t*);
bool Wh_SetFunctionHook(void*,void*,void**);
