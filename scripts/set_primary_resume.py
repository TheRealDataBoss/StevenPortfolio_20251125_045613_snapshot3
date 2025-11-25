from django.core.files import File
from django.db import transaction
from portfolio.models import Resume
import os, sys

# absolute path to the file we copied into media/resumes
media_resumes = r'C:\Users\Steven\portfolio\media\resumes' if False else r'C:\Users\Steven\portfolio\media\resumes'
file_name = r'Steven_Wazlavek_Resume.pdf'
abs_path = os.path.join(media_resumes, file_name)

if not os.path.exists(abs_path):
    print('ERROR: resume file not found at', abs_path)
    sys.exit(1)

print('Using file:', abs_path)

# Use an atomic block so we don't leave DB in half-state
with transaction.atomic():
    # mark any existing resume as not primary
    Resume.objects.update(is_primary=False)

    # create the new Resume object and save file to the FileField
    r = Resume.objects.create(category='Primary', is_primary=True)
    with open(abs_path, 'rb') as f:
        r.file.save(file_name, File(f), save=True)
    print('Created resume id=%s file=%s is_primary=%s' % (r.pk, r.file.name, r.is_primary))

# Done
