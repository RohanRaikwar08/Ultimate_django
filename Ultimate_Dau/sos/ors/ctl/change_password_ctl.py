from django.shortcuts import render, redirect

from .base_ctl import BaseCtl
from ..service.user_service import UserService
from ..utility.data_validator import DataValidator


class ChangePasswordCtl(BaseCtl):

    def request_to_form(self, request):
        self.form['old_password'] = request.POST.get('oldPassword')
        self.form['new_password'] = request.POST.get('newPassword')
        self.form['confirm_password'] = request.POST.get('confirmPassword')

    def input_validation(self, request):
        input_error = self.form['input_error']
        input_error['error'] = False

        if (DataValidator.is_null(request.POST.get("oldPassword", ''))):
            input_error['old_password'] = 'Old Password is required'
            input_error['error'] = True
        elif not (DataValidator.is_password(request.POST.get("oldPassword", ''))):
            input_error['old_password'] = 'Password must be 8+ characters with a letter, number, and symbol'
            input_error['error'] = True

        if (DataValidator.is_null(request.POST.get("newPassword", ''))):
            input_error['new_password'] = 'New Password is required'
            input_error['error'] = True
        elif not (DataValidator.is_password(request.POST.get("newPassword", ''))):
            input_error['new_password'] = 'Password must be 8+ characters with a letter, number, and symbol'
            input_error['error'] = True

        new_password = request.POST.get("newPassword", '')
        confirm_password = request.POST.get("confirmPassword", '')

        if (DataValidator.is_null(request.POST.get("confirmPassword", ''))):
            input_error['confirm_password'] = 'Confirm Password is required'
            input_error['error'] = True
        elif not (DataValidator.is_password(request.POST.get("confirmPassword", ''))):
            input_error['confirm_password'] = 'Password must be 8+ characters with a letter, number, and symbol'
            input_error['error'] = True

        elif (new_password != confirm_password):
            input_error['confirm_password'] = 'New Password & Confirm Password Must Be Same'
            input_error['error'] = True

        return input_error['error']

    def display(self, request, params={}):
        return render(request, self.get_template(), {'form': self.form})

    def submit(self, request):

        try:
            if (self.form.get('new_password') != (self.form.get('confirm_password'))):
                self.form['error'] = True
                self.form['message'] = 'NEW PASSWORD AND CONFIRM PASSWORD MUST BE SAME'

            else:
                user_json = request.session.get('user')

                self.get_service().change_password(user_json.get('id'), self.form['old_password'],
                                                   self.form['new_password'])

                self.form['error'] = False
                self.form['message'] = "Password Changed Successfully...!!!"

        except Exception as e:
            self.form['error'] = True
            self.form['message'] = str(e)

        return render(request, self.get_template(), {'form': self.form})

    def get_service(self):
        return UserService()

    def get_template(self):
        return 'change_password.html'
