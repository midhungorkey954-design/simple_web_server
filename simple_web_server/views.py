from django.http import HttpResponse


def device_specs(request):
  content = """Device Specifications

Reference no : 26018113
Device Name : TL15-53M-G2
Processor : Intel(R) Core(TM) 5 210H
Platform : Windows 11
CPU Cores (logical) : 12
Installed RAM : 16 GB
Device Storage : 512 GB
System Type : 64-bit Operating System"""

  return HttpResponse(content, content_type="text/plain; charset=utf-8")