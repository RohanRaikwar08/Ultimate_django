from django.shortcuts import render, redirect


class FrontCtlMiddleware:
    # URLs open to everyone, even without login
    PUBLIC_PATHS = [
        '/', '/ors/Registration/', '/ors/Login/',
        '/ors/Welcome/', '/ors/logout/', '/ors/ForgetPassword/',
    ]

    # URL prefixes a Student is allowed to open (add more here)
    STUDENT_ALLOWED = (
        '/ors/Welcome/',
        '/ors/MarksheetList/',
        '/ors/collegeList/',
        '/ors/SubjectList/',
        '/ors/CourseList/',
        '/ors/MyProfile/',
        '/ors/ChangePassword/',
        '/ors/logout/',
    )

    FACULTY_ALLOWED = (
        '/ors/Welcome/', '/ors/Marksheet/', '/ors/college/', '/ors/Subject/', '/ors/Course/', '/ors/Student/',
        '/ors/MarksheetList/',
        '/ors/collegeList/',
        '/ors/SubjectList/',
        '/ors/CourseList/',
        '/ors/StudentList/',
        '/ors/FacultyList/',
        '/ors/MyProfile/',
        '/ors/ChangePassword/',
        '/ors/logout/',
    )

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        path = request.path_info

        if path in self.PUBLIC_PATHS:
            return self.get_response(request)

        user = request.session.get('user', None)

        # 1. Not logged in
        if user is None:
            form = {
                'message': "Session expired... plz login again..!!",
                'error': True,
            }
            return render(request, 'login.html', {'form': form})

        # 2. Student: only the allowed controllers
        if user.get('role_name') == 'student':
            if not path.startswith(self.STUDENT_ALLOWED):
                return redirect('/ors/Welcome/')

        # 3. faculty: only the allowed controllers
        if user.get('role_name') == 'Faculty':
            if not path.startswith(self.FACULTY_ALLOWED):
                return redirect('/ors/Welcome/')

        return self.get_response(request)