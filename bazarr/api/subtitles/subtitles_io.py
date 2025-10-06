# coding=utf-8

import os
from flask import request
from flask_restx import Resource, Namespace, reqparse

from ..utils import authenticate

api_ns_subtitles_io = Namespace('Subtitles I/O', description='Read and write subtitles files')


@api_ns_subtitles_io.route('/subtitles/io')
class SubtitlesIO(Resource):
    get_request_parser = reqparse.RequestParser()
    get_request_parser.add_argument('path', type=str, required=True, help='External subtitles file path')

    @authenticate
    @api_ns_subtitles_io.response(200, 'Success')
    @api_ns_subtitles_io.response(401, 'Not Authenticated')
    @api_ns_subtitles_io.response(500, 'Subtitles file not found. Path mapping issue?')
    @api_ns_subtitles_io.doc(parser=get_request_parser)
    def get(self):
        """Return subtitles file content."""
        args = self.get_request_parser.parse_args()
        subtitles_path = args.get('path')

        if not os.path.exists(subtitles_path):
            return 'Subtitles file not found. Path mapping issue?', 500

        try:
            with open(subtitles_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return content, 200
        except Exception as e:
            return f"Failed to read subtitle file: {e}", 500

    post_request_parser = reqparse.RequestParser()
    post_request_parser.add_argument('path', type=str, required=True, help='Subtitles file path')
    post_request_parser.add_argument('content', type=str, required=True, help='New content for the subtitle file')

    @authenticate
    @api_ns_subtitles_io.doc(parser=post_request_parser)
    @api_ns_subtitles_io.response(204, 'Success')
    @api_ns_subtitles_io.response(401, 'Not Authenticated')
    @api_ns_subtitles_io.response(409, 'Unable to write to subtitles file. Check logs.')
    def post(self):
        """Write content to subtitles file."""
        args = self.post_request_parser.parse_args()
        subtitles_path = args.get('path')
        content = args.get('content')

        try:
            with open(subtitles_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return '', 204
        except Exception as e:
            return f"Failed to write to subtitle file: {e}", 409