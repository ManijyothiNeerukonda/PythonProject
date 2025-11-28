def format_name(f_name, l_name):
    """
    :param f_name: it takes the first name as an argument
    :param l_name: it takes the last name as an argument
    :return: it returns the fullname as an argument
    """
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"{formated_f_name} {formated_l_name}"


formatted_name = format_name("AnGeLa", "YU")

length = len(formatted_name)



